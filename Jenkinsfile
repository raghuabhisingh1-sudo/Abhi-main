
pipeline {
    agent any
environment {
        DB_PASSWORD = credentials('DB_PASSWORD')
    }
    stages {
        stage('Code download') {
            steps {
                echo 'Code GitHub se aa gaya'
                sh 'ls -la'
            }
        }

        stage('Website files check') {
            steps {
                sh 'ls -la website'
                sh 'test -f website/about.html'
            }
        }
    }

    post {
        always {
            echo 'Pipeline khatam hui'
        }

        success {
            echo 'Sab theek raha'

            emailext(
                subject: "SUCCESS: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                body: "Build successful. Details: ${env.BUILD_URL}",
                to: 'raghuabhisingh1@gmail.com'
            )
        }

        failure {
            echo 'Kuch fail hua'

            emailext(
                subject: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                body: "Build failed. Logs: ${env.BUILD_URL}",
                to: 'raghuabhisingh1@gmail.com'
            )
        }
    }
}
