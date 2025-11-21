from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import pandas as pd
import io, json

SAMPLE = str(Path := __import__('pathlib').Path("/mnt/data/sigmavalue_project/sample_data/sample.csv"))

@csrf_exempt
def analyze_view(request):
    '''
    POST optional form-data 'file' and 'query' (area or comparison)
    Returns JSON:
    { summary: str, chart: {labels:[], datasets:[{label,data}]}, table: [rows...] }
    '''
    # Read file from upload if present, else use sample
    try:
        if request.method == 'POST' and request.FILES.get('file'):
            f = request.FILES['file']
            df = pd.read_csv(f) if f.name.lower().endswith('.csv') else pd.read_excel(f)
        else:
            df = pd.read_csv(SAMPLE)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

    query = request.POST.get('query', '').strip()
    if not query:
        # default: return overall summary
        qdf = df
        summary = f"Dataset contains {len(df)} rows across areas: {', '.join(sorted(df['area'].unique()))}."
    else:
        # simplistic handling: single area or 'compare A and B'
        if 'compare' in query.lower() and ' and ' in query.lower():
            parts = [p.strip() for p in query.split('and')]
            parts = [p.replace('compare','').strip() for p in parts]
            qdf = df[df['area'].isin(parts)]
            summary = f"Comparison between {', '.join(parts)}: showing {len(qdf)} rows."
        else:
            area = query
            qdf = df[df['area'].str.lower().str.contains(area.lower())]
            summary = f"Filtered {len(qdf)} rows for area matching '{area}'."

    # prepare chart data: price per year aggregated by mean
    try:
        price_trend = qdf.groupby('year')['price'].mean().sort_index()
        labels = [str(int(x)) for x in price_trend.index]
        data = [float(x) for x in price_trend.values]
    except Exception:
        labels, data = [], []

    table = qdf.fillna('').to_dict(orient='records')

    return JsonResponse({
        'summary': summary,
        'chart': {'labels': labels, 'datasets': [{'label': 'Average Price', 'data': data}]},
        'table': table
    })
