@app.get('/api/monitor')
def monitor(
    request: Request,
    application_id: int
):
    require(request)

    with database() as cur:
        cur.execute(
            '''
            SELECT id,name,url
            FROM applications
            WHERE id=%s
            ''',
            (application_id,)
        )

        app_row = cur.fetchone()

        if not app_row:
            raise HTTPException(
                404,
                'Application not found'
            )

    return {
        'cpu': psutil.cpu_percent(interval=0.1),
        'memory': psutil.virtual_memory().percent,
        'response_ms': None,
        'note': (
            'CPU and memory are for the FastAPI host. '
            'Application response-time monitoring '
            'is not configured.'
        )
    }