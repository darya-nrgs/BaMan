Bikhabi Project

http://127.0.0.1:8000/ul : you can see the userLIst as superuser

http://127.0.0.1:8000/ul/rest-auth/registration : you can register   ( username & email , pass1 & pass2 )

http://127.0.0.1:8000/ul/signin : you can login ( username or email address & pass )


fix:

-check : I want my authenticated user to see a person's phone who added in a post. but I don't want them to have access to my phone lists
-login with google account
-verify email after all the other changes (because you need console.cloud.google.com for your project) 
 -



**I don't need them
http://127.0.0.1:8000/ul/rest-auth/login/ : you can login ( must include username & pass )
http://127.0.0.1:8000/ul/signup/ : it's wrong

my app name in google cloud console is : BaMan

client id :"373417502264-v74i0m7prl6esrd8ak7gl1flkr7vffru.apps.googleusercontent.com"

project_id:"baman-431513"

client_secret:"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"

auth_uri:"https://accounts.google.com/o/oauth2/auth"

token_uri:"https://oauth2.googleapis.com/token"

redirected_url : 'http://localhost:8080/Callback', 'http://localhost:8080'

auth_provider_x509_cert_url:"https://www.googleapis.com/oauth2/v1/certs"

redirect_uris:SOCIAL_AUTH_GOOGLE_OAUTH2_KEY

javascript_origins":["http://localhost"]

Your app password for your device (GMAIL)
gbnb trls yzbo psdf



https://accounts.google.com/o/oauth2/v2/auth?redirect_uri='http://localhost:8080/Callback'&prompt=consent&response_type=code&client_id="373417502264-v74i0m7prl6esrd8ak7gl1flkr7vffru.apps.googleusercontent.com"&scope=openid%20email&access_type=offline
