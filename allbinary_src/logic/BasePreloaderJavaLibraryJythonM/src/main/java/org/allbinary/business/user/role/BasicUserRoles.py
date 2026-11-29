# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicUserRoles(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.roleVector = BasicArrayListD()

    def __init__(self):
        BasicUserRoles._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicUserRoles.instance
    

    # throws Exception
    def getRole(self, role):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        roleVector = self.getAll()
        size = roleVector.size()
        for index in range(0, size):
            userRole = roleVector.get(index)
            if ((role > unicode(userRole)) - (role < unicode(userRole))) == 0:
                return userRole
        raise Exception("Unable to get role - Unknown Role")
    

    def getAll(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.roleVector
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _BasicUserRoles_instance():
    return BasicUserRoles()

lazy_static(BasicUserRoles, "instance", _BasicUserRoles_instance)

