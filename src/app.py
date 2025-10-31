from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from src.query_parser import parse_states, parse_years
from src.data_processor import avg_rainfall, top_crops
from src.response_generator import format_rainfall_answer, format_top_crops

app = FastAPI(title='Agri Insight API')

# Allow all CORS origins and methods (for frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*']
)

# Change GET → POST and accept JSON body
@app.post('/ask')
async def ask(request: Request):
    data = await request.json()
    Q = data.get('query', '')

    states = parse_states(Q)
    years = parse_years(Q)

    if len(states) >= 2 and 'rainfall' in Q.lower():
        df = avg_rainfall(states, years[0], years[1])

        # Produce top crops for each state
        crops = {}
        for s in states:
            crops[s] = top_crops(s, 'Foodgrain', years[0], years[1], m=3).to_dict(orient='records')

        return {
            'query': Q,
            'years': years,
            'rainfall_summary': df.to_dict(orient='records'),
            'rainfall_text': format_rainfall_answer(df),
            'top_crops': crops,
            'citations': [
                {'dataset_name': 'IMD Rainfall (sample CSV)', 'url': 'https://data.gov.in/dataset/imd-rainfall'},
                {'dataset_name': 'Crop Production (sample CSV)', 'url': 'https://data.gov.in/dataset/agr-crop-production'}
            ]
        }

    return {
        'error': 'Could not parse question or insufficient entities detected. '
                 'Try: Compare rainfall in Kerala and Tamil Nadu for the last 3 years.'
    }
