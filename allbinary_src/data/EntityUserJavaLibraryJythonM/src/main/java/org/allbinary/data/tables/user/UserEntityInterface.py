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
# package org.allbinary.data.tables.user

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class UserEntityInterface(BasicDataTableInterface):
    

    # throws Exception
    def getAdministrators(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(storeFrontInterface="StoreFrontInterface")
    def getStoreManagers(self, storeFrontInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        raise NotImplementedError()
    

    # throws Exception
    def getCustomers(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(userRole="UserRole")
    def getUsersWithRole(self, userRole):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(storeFrontInterface="StoreFrontInterface")
    def getUsers(self, storeFrontInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(userName="str")
    def getUser(self, userName):
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        raise NotImplementedError()
    

    @java_hints(userName="str", password="str")
    def login(self, userName, password):
        raise NotImplementedError()
    

    @java_hints(key="str", value="str")
    def deleteWhere(self, key, value):
        raise NotImplementedError()
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    @java_hints(userName="str", updatedValues="HashMap")
    def update(self, userName, updatedValues):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.business.user.role.UserRole import UserRole


