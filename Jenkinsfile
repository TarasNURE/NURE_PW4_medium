pipeline {
    agent any
    options { skipDefaultCheckout(true) }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Build') {
            steps {
                sh 'docker build -t nure-iris-api:jenkins-${BUILD_NUMBER} .'
            }
        }
        stage('Tests') {
            steps {
                sh 'docker run --rm nure-iris-api:jenkins-${BUILD_NUMBER} python -m unittest -v'
            }
        }
    }
}
