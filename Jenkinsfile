notify:
    needs: [build, deploy]
    if: always()
    runs-on: ubuntu-latest
    steps:
      - name: Mail bhejo
        uses: dawidd6/action-send-mail@v3
        with:
          server_address: smtp.gmail.com
          server_port: 465
          secure: true
          username: ${{ secrets.MAIL_USERNAME }}
          password: ${{ secrets.MAIL_PASSWORD }}
          subject: "Pipeline result - ${{ github.repository }}"
          to: ${{ secrets.MAIL_USERNAME }}
          from: GitHub Pipeline
          body: |
            Build: ${{ needs.build.result }}
            Deploy: ${{ needs.deploy.result }}
            Run: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}
