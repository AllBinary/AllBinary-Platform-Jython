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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.business.user.role.UserRole import UserRole


@java_inherited_overloads
class UserRoleB(UserRole):
    roleVector = None
    _lock = threading.RLock()
    

    def __init__(self, aBasicUserRole, aUserFactoryInterface):
        from ab.org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface
        super(UserRoleB, self).__init__(aBasicUserRole, aUserFactoryInterface)
        UserRoleB.roleVector.add(self)
    

    # throws Exception
    @staticmethod
    def getRole(role):
        with UserRoleB._lock:
            return UserRoleB._getRole_unlocked(role)

    @staticmethod
    def _getRole_unlocked(role):
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        UserRoleFactory.getInstance()
        if not (StringValidationUtil.getInstance().isEmpty(role)):
            roleVector = UserRoleB.getAll()
            size = roleVector.size()
            for index in range(0, size):
                userRole = roleVector.get(index)
                if ((role > unicode(userRole)) - (role < unicode(userRole))) == 0:
                    return userRole
        raise Exception("Unable to get role - Unknown Role = " + role)
    

    @staticmethod
    def getAll():
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        UserRoleFactory.getInstance()
        return UserRoleB.roleVector
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil


def _UserRoleB_roleVector():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(UserRoleB, "roleVector", _UserRoleB_roleVector)

