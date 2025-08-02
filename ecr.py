import boto3

ecr_client = boto3.client('ecr')

repository_name = 'my-cloud-native-monitoring-repo'

try:
    response = ecr_client.create_repository(repositoryName=repository_name)
    repository_uri = response['repository']['repositoryUri']
    print(f'Repository created: {repository_uri}')
except ecr_client.exceptions.RepositoryAlreadyExistsException:
    response = ecr_client.describe_repositories(repositoryNames=[repository_name])
    repository_uri = response['repositories'][0]['repositoryUri']
    print(f'Repository already exists: {repository_uri}')

print(f'You can now push images to: {repository_uri}')
