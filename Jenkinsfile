pipeline {
    agent any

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

post {
    success {
        emailext(
            subject: "सफल: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
            body: "बिल्ड सफल रहा। विवरण यहाँ देखें: ${env.BUILD_URL}",
            to: 'raghuabhisingh1@gmail.com'
        )
    }
    failure {
        emailext(
            subject: "फेल: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
            body: "बिल्ड फेल हो गया। लॉग यहाँ देखें: ${env.BUILD_URL}",
            to: 'raghuabhisingh1@gmail.com'
        )
    }
}
}
