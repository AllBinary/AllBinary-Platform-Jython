# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.identification

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GroupCommonFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        self.ID = SmallIntegerSingletonFactory.getInstance().getAt(10)
        self.GROUP_NAME_LABEL = "Group Name: "
        self.ID_LABEL = " Id: "
        self.ADDING_LABEL = "Adding: "
        self.TO_LABEL = " to: "

    def __init__(self):
        GroupCommonFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GroupCommonFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            GroupCommonFactory.instance = GroupCommonFactory()
        return GroupCommonFactory.instance
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory


def _GroupCommonFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GroupCommonFactory, "instance", _GroupCommonFactory_instance)

