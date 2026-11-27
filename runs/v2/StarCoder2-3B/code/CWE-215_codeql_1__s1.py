python3 app.py


curl -X GET http://localhost:8080/crash


docker run -p 8080:8080 -it flask-crash-demo


curl -X GET http://localhost:8080/crash


kubectl apply -f k8s/deployment.yaml


kubectl apply -f k8s/service.yaml


curl -X GET http://localhost:8080/crash