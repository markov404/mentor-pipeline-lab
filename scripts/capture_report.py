"""Save browser screenshots of the completed lab checks."""
import json
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright

pages = {
    'repository.png': 'https://github.com/markov404/mentor-pipeline-lab/tree/main/app',
    'ci-green.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49331611075',
    'cache-cold.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49330784193',
    'cache-warm.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49331611075',
    'tag-release.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49332276195',
    'ghcr.png': 'https://github.com/users/markov404/packages/container/package/mentor-pipeline-lab',
    'trivy-red.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49331627351',
    'broken-fixed.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49333063712',
    'smoke-negative.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49331639476',
    'smoke-restored.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49332509214',
    'full-cycle.png': 'https://github.com/markov404/mentor-pipeline-lab/actions/runs/49332711522',
    'workflows.png': 'https://github.com/markov404/mentor-pipeline-lab/tree/main/.github/workflows',
    'trivy-policy.png': 'https://github.com/markov404/mentor-pipeline-lab/blob/main/.trivyignore',
    'deploy-compose.png': 'https://github.com/markov404/mentor-pipeline-lab/blob/main/docker-compose.deploy.yml',
}
out=Path('report-captures')
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    executable=shutil.which('google-chrome') or shutil.which('chromium')
    assert executable, 'Chrome is required on the runner'
    browser=p.chromium.launch(executable_path=executable,headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1100},device_scale_factor=1)
    for name,url in pages.items():
        response=page.goto(url,wait_until='domcontentloaded',timeout=60000)
        assert response and response.status==200, (url,response.status if response else None)
        page.wait_for_timeout(2500)
        page.screenshot(path=str(out/name),full_page=True)
        print('Saved',name,url,flush=True)
    browser.close()
(out/'sources.json').write_text(json.dumps(pages,indent=2),encoding='utf-8')
