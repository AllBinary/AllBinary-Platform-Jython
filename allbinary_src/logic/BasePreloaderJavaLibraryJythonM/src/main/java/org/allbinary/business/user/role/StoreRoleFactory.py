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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class StoreRoleFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.roles = BasicArrayListD()
        self.subscriberRoles = BasicArrayListD()
        self.wholesaleRoles = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return StoreRoleFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.business.user.role.BasicUserRoleFactory import BasicUserRoleFactory
        StoreRoleFactory._init_fields(self)
        basicUserRoleFactory = BasicUserRoleFactory.getInstance()
        self.roles.add(basicUserRoleFactory.CUSTOMER)
        self.roles.add(basicUserRoleFactory.SUBSCRIBERCUSTOMER)
        self.roles.add(basicUserRoleFactory.WHOLESALECUSTOMER)
        self.subscriberRoles.add(basicUserRoleFactory.SUBSCRIBERCUSTOMER)
        self.wholesaleRoles.add(basicUserRoleFactory.WHOLESALECUSTOMER)
    

    def getRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.roles
    

    def getSubscriberRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.subscriberRoles
    

    def getWholesaleRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.wholesaleRoles
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _StoreRoleFactory_instance():
    return StoreRoleFactory()

lazy_static(StoreRoleFactory, "instance", _StoreRoleFactory_instance)

