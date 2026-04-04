pipeline {
    agent any

    environment {
        DOCKER_USERNAME = "praneshl"
        IMAGE_NAME = "shopping-app"
    }

    stages {
        stage('Clone') {
            steps {
                git branch: 'main', url: 'https://github.com/pranesh-loganathan/OnlineShoppingSystem.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    sh "docker build -t $DOCKER_USERNAME/$IMAGE_NAME ."
                }
            }
        }

        stage('Push to DockerHub') {
            steps {
                script {
                    withCredentials([usernamePassword(credentialsId: 'dockerhub-cred', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                        sh "echo $PASS | docker login -u $USER --password-stdin"
                        sh "docker push $DOCKER_USERNAME/$IMAGE_NAME"
                    }
                }
            }
        }
    }
}