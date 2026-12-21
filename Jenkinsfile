pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Downloading project from GitHub'
                checkout scm
            }
        }

        stage('Test Flask') {
            steps {
                dir('flask-app') {
                    sh 'python3 -m pip install -r requirements.txt'
                    sh 'python3 -m pytest -v'
                }
            }
        }

        stage('Test Java') {
            steps {
                dir('java-app') {
                    sh 'mvn test'
                }
            }
        }

        stage('Build Flask Docker Image') {
            steps {
                sh 'docker build -t sathwika369/flask-app:1.1 ./flask-app'
            }
        }

        stage('Build Java Docker Image') {
            steps {
                sh 'docker build -t sathwika369/java-app:1.1 ./java-app'
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker compose up -d'
            }
        }
    }
}
