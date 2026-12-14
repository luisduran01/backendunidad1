from django.contrib.auth.models import User
from django.test import TestCase
from django.test import Client
from unittest.mock import patch
from .models import ConversacionIA
import json
from types import SimpleNamespace
from rest_framework_simplejwt.tokens import RefreshToken


class LlmChatApiTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='llmtest', password='test-1234')
        self.client = Client()
        self.client.login(username='llmtest', password='test-1234')

    def test_chat_sin_clave_retorna_error_controlado(self):
        with patch.dict('os.environ', {'GROQ_API_KEY': ''}):
            response = self.client.post('/llm/api/chat/', json.dumps({'message': '¿Qué stock está crítico?'}), content_type='application/json')
        self.assertEqual(response.status_code, 503)
        self.assertIn('GROQ_API_KEY', response.json()['error'])

    def test_mensaje_vacio_retorna_bad_request(self):
        response = self.client.post('/llm/api/chat/', json.dumps({'message': ''}), content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_chat_jwt_funciona_sin_cookie_csrf(self):
        client = Client(enforce_csrf_checks=True)
        access_token = str(RefreshToken.for_user(self.user).access_token)
        completion = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content='Hay tres productos críticos.'))]
        )

        with patch.dict('os.environ', {'GROQ_API_KEY': 'test-key', 'GROQ_MODEL': ''}), \
                patch('llm.views.Groq') as groq:
            groq.return_value.chat.completions.create.return_value = completion
            response = client.post(
                '/llm/api/chat/',
                json.dumps({'message': '¿Qué productos están críticos?'}),
                content_type='application/json',
                HTTP_AUTHORIZATION=f'Bearer {access_token}',
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['response'], 'Hay tres productos críticos.')
        self.assertEqual(
            groq.return_value.chat.completions.create.call_args.kwargs['model'],
            'openai/gpt-oss-20b',
        )
        self.assertTrue(ConversacionIA.objects.filter(usuario=self.user).exists())

    def test_chat_con_sesion_sigue_exigiendo_csrf(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)

        response = client.post(
            '/llm/api/chat/',
            json.dumps({'message': 'Hola'}),
            content_type='application/json',
        )

        self.assertEqual(response.status_code, 403)
