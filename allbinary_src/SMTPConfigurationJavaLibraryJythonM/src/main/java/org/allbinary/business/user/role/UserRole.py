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
# package org.allbinary.business.user.role

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
# from java.io.Serializable import Serializable


class UserRole(object):

    def _init_fields(self):
        if "basicUserRole" not in vars(self): self.basicUserRole = None
        if "userFactoryInterface" not in vars(self): self.userFactoryInterface = None
    

    @java_hints(aBasicUserRole="BasicUserRole", aUserFactoryInterface="UserFactoryInterface")
    def __init__(self, aBasicUserRole, aUserFactoryInterface):
        from ab.org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface
        UserRole._init_fields(self)
        self.basicUserRole = aBasicUserRole
        self.userFactoryInterface = aUserFactoryInterface
    

    def toString(self):
        return unicode(self.basicUserRole)

    def __str__(self):
        return self.toString()
    

    def getBasicUserRole(self):
        return self.basicUserRole
    

    # throws Exception
    def getUserFactory(self):
        from ab.org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface
        return self.userFactoryInterface
    

    def getSessionTimeout(self):
        return self.basicUserRole.getSessionTimeout()
    

    def getSessionInactivityTimeout(self):
        return self.basicUserRole.getSessionInactivityTimeout()
# from org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface


