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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class CreateUserFactory(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(hashMap="HashMap")
    def getInstance(hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.business.user.role.UserRoleB import UserRoleB
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if hashMap is not None:
            roleString = hashMap.get(UserRoleData.NAME)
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


