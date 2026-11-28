pipeline {
    agent {
        label 'linux-docker'
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate') {
            steps {
                sh 'python3 -m py_compile portal/app.py'
                sh 'python3 -m unittest discover -s tests -v'
                sh 'bash -n scripts/health-check.sh'
            }
        }

        stage('Build') {
            steps {
                sh 'docker build -t ministry-portal:ci .'
            }
        }
    }
}
