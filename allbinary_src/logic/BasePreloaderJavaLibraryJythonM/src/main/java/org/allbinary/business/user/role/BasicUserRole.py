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

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from java.io.Serializable import Serializable


class BasicUserRole(object):

    def _init_fields(self):
        if "m_int_RoleId" not in vars(self): self.m_int_RoleId = 0
        if "role" not in vars(self): self.role = None
        if "displayValue" not in vars(self): self.displayValue = None
        if "sessionTimeout" not in vars(self): self.sessionTimeout = 0
        if "sessionInactivityTimeout" not in vars(self): self.sessionInactivityTimeout = 0

    def __init__(self, *args):
        if len(args) == 4:
            BasicUserRole._constructor4(self, *args)
        elif len(args) == 5:
            BasicUserRole._constructor5(self, *args)
    

    @java_hints(aRole="str", a_int_RoleId="int", aSessionTimeout="long", aSessionInactivityTimeout="long")
    def _constructor4(self, aRole, a_int_RoleId, aSessionTimeout, aSessionInactivityTimeout):
        BasicUserRole._constructor5(self, aRole, aRole, a_int_RoleId, aSessionTimeout, aSessionInactivityTimeout)
    

    @java_hints(aRole="str", aDisplayValue="str", a_int_RoleId="int", aSessionTimeout="long", aSessionInactivityTimeout="long")
    def _constructor5(self, aRole, aDisplayValue, a_int_RoleId, aSessionTimeout, aSessionInactivityTimeout):
        from ab.org.allbinary.business.user.role.BasicUserRoles import BasicUserRoles
        BasicUserRole._init_fields(self)
        self.m_int_RoleId = a_int_RoleId
        self.role = aRole
        self.displayValue = aDisplayValue
        self.sessionTimeout = aSessionTimeout
        self.sessionInactivityTimeout = aSessionInactivityTimeout
        BasicUserRoles.getInstance().roleVector.add(self)
    

    def getRoleId(self):
        return self.m_int_RoleId
    

    def getRole(self):
        return self.role
    

    def getSessionTimeout(self):
        return self.sessionTimeout
    

    def getSessionInactivityTimeout(self):
        return self.sessionInactivityTimeout
    

    @java_hints(basicUserRole="BasicUserRole")
    def equals(self, basicUserRole):
        if self.getRoleId() == basicUserRole.getRoleId():
            return True
        return False

    @java_hints(other="object")
    def __eq__(self, other):
        return self.equals(other)

    __hash__ = object.__hash__
    

    def toString(self):
        return self.getRole()

    def __str__(self):
        return self.toString()


