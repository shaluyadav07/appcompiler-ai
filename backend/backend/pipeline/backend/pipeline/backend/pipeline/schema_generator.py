def generate(data):

    return {

        "ui":{

            "pages":[
                "dashboard"
            ]
        },

        "api":{

            "/login":"POST"
        },

        "database":{

            "users":[
                "id",
                "email"
            ]
        },

        "auth":{

            "admin":[
                "all"
            ]
        }

    }
