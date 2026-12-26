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
# package org.allbinary.business.context.modules.storefront.statistics.users

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsInterface import StoreFrontUsersStatisticsInterface


class StoreFrontUsersStatistics(StoreFrontUsersStatisticsInterface):

    def _init_fields(self):
        if "totalNumberOfUsers" not in vars(self): self.totalNumberOfUsers = None
        if "totalUsersByRoleHashMap" not in vars(self): self.totalUsersByRoleHashMap = None
    

    @java_hints(storeFrontInterface="StoreFrontInterface")
    def __init__(self, storeFrontInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
        from ab.org.allbinary.logic.StdUtil import StdUtil
        StoreFrontUsersStatistics._init_fields(self)
        self.totalUsersByRoleHashMap = StdUtil.getInstance().createHashMap()
        userEntityInterface = UserEntityFactory.getInstance()
        userVector = userEntityInterface.getCustomers()
        self.totalNumberOfUsers = int(userVector.size())
        size = userVector.size()
        for index in range(0, size):
            userInterface = userVector.get(index)
            nextUserRole = userInterface.getRole()
            currentNumberOfUsersForRole = self.getNewTotal(nextUserRole)
            self.totalUsersByRoleHashMap.put(nextUserRole, currentNumberOfUsersForRole)
    

    @java_hints(userRole="UserRole")
    def getNewTotal(self, userRole):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        numberOfUsersForRoleLong = self.totalUsersByRoleHashMap.get(userRole)
        if numberOfUsersForRoleLong is None:
            numberOfUsersForRoleLong = int(0)
        return int((_jw if [_jw for _jw in (int(numberOfUsersForRoleLong) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))
    

    def getNumberOfUsers(self):
        return self.totalNumberOfUsers
    

    @java_hints(role="str")
    def getNumberOfUsersByRole(self, role):
        totalForRole = self.totalUsersByRoleHashMap.get(role)
        return totalForRole
    

    def toHashMap(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsData import StoreFrontUsersStatisticsData
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(StoreFrontUsersStatisticsData.getInstance().NUMBEROFUSERS, unicode(self.getNumberOfUsers()))
        setOfUserRoles = self.totalUsersByRoleHashMap.keySet()
        nextUserRole = None
        userRoleArray = setOfUserRoles.toArray()
        size = len(userRoleArray)
        for index in range(0, size):
            nextUserRole = userRoleArray[index]
            totalForRole = self.totalUsersByRoleHashMap.get(nextUserRole)
            hashMap.put(unicode(nextUserRole), unicode(totalForRole))
        return hashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return None
    

    def getKey(self):
        return None
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
# from org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface
# from org.allbinary.logic.StdUtil import StdUtil


