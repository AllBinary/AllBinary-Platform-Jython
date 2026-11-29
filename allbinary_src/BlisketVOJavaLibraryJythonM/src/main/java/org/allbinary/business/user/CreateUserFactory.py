# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.business.user

from __future__ import absolute_import, division, print_function, unicode_literals



class CreateUserFactory(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def getInstance(hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.business.user.role.UserRoleB import UserRoleB
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if hashMap is not None:
            roleString = hashMap.get(unicode(UserRoleData.NAME))
            if not (StringValidationUtil.getInstance().isEmpty(roleString)):
                role = UserRoleB.getRole(roleString)
                return role.getUserFactory().getInstance(hashMap)
            else:
                raise Exception("No Role Specified")
        else:
            raise Exception("Null HashMap")
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.business.user.role.UserRoleB import UserRoleB
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil


