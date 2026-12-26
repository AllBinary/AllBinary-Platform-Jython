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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.business.user.role.UserRole import UserRole


@java_inherited_overloads
class UserRoleB(UserRole):
    CLASS_LOCK_OBJECT = None
    roleVector = None
    _lock = threading.RLock()
    

    @java_hints(aBasicUserRole="BasicUserRole", aUserFactoryInterface="UserFactoryInterface")
    def __init__(self, aBasicUserRole, aUserFactoryInterface):
        from ab.org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface
        super(UserRoleB, self).__init__(aBasicUserRole, aUserFactoryInterface)
        UserRoleB.roleVector.add(self)
    

    # throws Exception
    @staticmethod
    @java_hints(role="str")
    def getRole(role):
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        with java_monitor(UserRoleB.CLASS_LOCK_OBJECT):
            UserRoleFactory.getInstance()
            if not (StringValidationUtil.getInstance().isEmpty(role)):
                roleVector = UserRoleB.getAll()
                size = roleVector.size()
                for index in range(0, size):
                    userRole = roleVector.get(index)
                    if java_compare_to(role, unicode(userRole)) == 0:
                        return userRole
            raise Exception("Unable to get role - Unknown Role = " + (role if role is not None else "null"))
    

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
# from org.allbinary.thread.SynchObject import SynchObject


def _UserRoleB_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(UserRoleB, "CLASS_LOCK_OBJECT", _UserRoleB_CLASS_LOCK_OBJECT)

def _UserRoleB_roleVector():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(UserRoleB, "roleVector", _UserRoleB_roleVector)

