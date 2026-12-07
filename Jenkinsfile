
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
        DOCKER_IMAGE = 'cithit/russoca'
        IMAGE_TAG = "lab51-${env.BUILD_NUMBER}"
        KUBECONFIG = credentials('russoca-225')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Static Code Testing') {
            steps {
                sh 'docker build --no-cache --target lint .'
            }
        }

        stage('Unit Testing') {
            steps {
                sh 'docker build --no-cache --target test .'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t "$DOCKER_IMAGE:$IMAGE_TAG" .'
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'roseaw-dockerhub',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login \
                            -u "$DOCKER_USER" --password-stdin
                        docker push "$DOCKER_IMAGE:$IMAGE_TAG"
                    '''
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                    sed "s|IMAGE_PLACEHOLDER|$DOCKER_IMAGE:$IMAGE_TAG|g" \
                        deployment.yaml | kubectl apply -f -

                    kubectl rollout status deployment/lab51-web \
                        --timeout=180s
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    kubectl get deployments
                    kubectl get pods
                    kubectl get services lab51-web
                    kubectl exec deployment/lab51-web -- python -c \
                        "import urllib.request; print(urllib.request.urlopen('http://lab51-web/health').read().decode())"
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Review console output.'
        }
    }
}
