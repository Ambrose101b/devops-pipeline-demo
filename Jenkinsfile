pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                // Pulls the latest code from your GitHub repo
                git branch: 'main', url: 'https://github.com/Ambrose101b/devops-pipeline-demo.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                // Builds the Docker container from your Dockerfile
                sh 'docker build -t system-check-app .'
            }
        }

        stage('Run Container') {
            steps {
                // Removes the old container if it exists, then runs the new one
                sh 'docker rm -f running-system-check || true'
                sh 'docker run --name running-system-check system-check-app'
            }
        }
    }
}
