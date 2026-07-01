const request = require('supertest');
const app = require('../index');

describe('Rotas da aplicacao', () => {
  test('GET / deve retornar status online', async () => {
    const response = await request(app).get('/');
    expect(response.statusCode).toBe(200);
    expect(response.body.status).toBe('online');
  });

  test('GET / deve retornar o nome do servidor', async () => {
    const response = await request(app).get('/');
    expect(response.body).toHaveProperty('server');
  });

  test('GET / deve retornar timestamp', async () => {
    const response = await request(app).get('/');
    expect(response.body).toHaveProperty('timestamp');
  });
});
