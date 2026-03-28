from requests import get, head, codes

URL_palmbus = r"https://www.data.gouv.fr/api/1/datasets/r/47bc8088-6c72-43ad-a959-a5bbdd1aa14f"

def main():
	r = head(url=URL_palmbus, allow_redirects=True)
	if r.status_code == codes.ok:
		print(r.headers)
	else:
		print(f"Error: {r.status_code}")
		return

if __name__ == "__main__":
	main()
