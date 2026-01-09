def handler(request):
    return {
        "statusCode": 200,
        "headers": {"content-type": "application/json"},
        "body": '{"message":"Hello from Python API on Vercel!"}'
    }
