from tasks.services.notifications import get_notifications

def notifications(request):

    if request.user.is_authenticated:

        return{

            "notifications":get_notifications(

                request.user

            )

        }

    return{

        "notifications":[]

    }