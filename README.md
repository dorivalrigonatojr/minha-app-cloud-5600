(venv) dorival_rigonato@cloudshell:~/minha-app-cloud$ curl -v http://localhost:8080/health
* Host localhost:8080 was resolved.
* IPv6: ::1
* IPv4: 127.0.0.1
*   Trying [::1]:8080...
* Immediate connect fail for ::1: Cannot assign requested address
*   Trying 127.0.0.1:8080...
* Connected to localhost (127.0.0.1) port 8080
> GET /health HTTP/1.1
> Host: localhost:8080
> User-Agent: curl/8.5.0
> Accept: */*
> 
127.0.0.1 - - [09/Dec/2026 15:33:31] "GET /health HTTP/1.1" 200 -
< HTTP/1.1 200 OK
< Server: Werkzeug/3.1.9 Python/3.12.3
< Date: Wed, 09 Dec 2026 15:33:31 GMT
< Content-Type: application/json
< Content-Length: 40
< Connection: close
< 
{"aluno_id":"aluno-5600","status":"ok"}
* Closing connection
(venv) dorival_rigonato@cloudshell:~/minha-app-cloud$ curl -v -X PUT http://localhost:8080/itens/1 \
-H "Content-Type: application/json" \
-d '{}'
* Host localhost:8080 was resolved.
* IPv6: ::1
* IPv4: 127.0.0.1
*   Trying [::1]:8080...
* Immediate connect fail for ::1: Cannot assign requested address
*   Trying 127.0.0.1:8080...
* Connected to localhost (127.0.0.1) port 8080
> PUT /itens/1 HTTP/1.1
> Host: localhost:8080
> User-Agent: curl/8.5.0
> Accept: */*
> Content-Type: application/json
> Content-Length: 2
> 
127.0.0.1 - - [09/Dec/2026 15:35:08] "PUT /itens/1 HTTP/1.1" 400 -
< HTTP/1.1 400 BAD REQUEST
< Server: Werkzeug/3.1.9 Python/3.12.3
< Date: Wed, 09 Dec 2026 15:35:08 GMT
< Content-Type: application/json
< Content-Length: 36
< Connection: close
< 
{"erro":"campo 'nome' obrigatorio"}
* Closing connection
(venv) dorival_rigonato@cloudshell:~/minha-app-cloud$ 
