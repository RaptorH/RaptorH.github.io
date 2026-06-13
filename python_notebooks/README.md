This folder is for loose Python notebooks used in portfolio projects.

Recommended workflow:

1. Create or activate the repo virtual environment.
2. Register the environment as a Jupyter kernel.
3. Save reusable code in `src/raptorh_mle/` and keep notebooks focused on analysis and storytelling.
4. Export charts to `assets/json/` or images to `assets/pngs/` when they should appear on the GitHub Pages site.

Useful commands:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m ipykernel install --user --name raptorh-mle --display-name "Python (raptorh-mle)"
```
