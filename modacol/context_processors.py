def user_role(request):
    if request.user.is_authenticated:
        rol = request.user.rol_tipo
        theme_map = {'ADMIN': 'admin', 'FLUJO_DE_CAJA': 'flujo', 'OPERATIVO': 'operativo'}
        return {
            'userRole': rol,
            'userTheme': theme_map.get(rol, 'operativo'),
        }
    return {'userRole': '', 'userTheme': 'operativo'}
