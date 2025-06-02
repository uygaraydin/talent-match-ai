from chain.chain import evaluate_cv_against_job

result = evaluate_cv_against_job("/Users/uygaraydin/Documents/Belgeler/uygar_aydin.pdf","https://www.linkedin.com/jobs/view/4230586684/?refId=1f3e6175-766d-471b-9d92-2e5a595c0064&trackingId=IpI2397JSda24E3I5TE1zg%3D%3D").to_dict()
print(result)
