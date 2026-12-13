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
        }
        failure {
            echo 'Kuch fail hua'
        }
    }
}
