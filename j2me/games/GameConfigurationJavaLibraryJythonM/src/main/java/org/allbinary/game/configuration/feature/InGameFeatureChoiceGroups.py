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
# package org.allbinary.game.configuration.feature

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InGameFeatureChoiceGroups(object):
    gameFeatureChoiceGroupsExclusive = None
    gameFeatureChoiceGroupsMultiple = None

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        self.hashtable = StdUtil.getInstance().createHashtable()
    

    def __init__(self):
        InGameFeatureChoiceGroups._init_fields(self)
    

    @staticmethod
    def getExclusiveInstance():
        return InGameFeatureChoiceGroups.gameFeatureChoiceGroupsExclusive
    

    @staticmethod
    def getMultipleInstance():
        return InGameFeatureChoiceGroups.gameFeatureChoiceGroupsMultiple
    

    def get(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.hashtable
    

    @java_hints(name="str", list_="BasicArrayList")
    def add(self, name, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.hashtable.put(name, list_)
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _InGameFeatureChoiceGroups_gameFeatureChoiceGroupsExclusive():
    return InGameFeatureChoiceGroups()

lazy_static(InGameFeatureChoiceGroups, "gameFeatureChoiceGroupsExclusive", _InGameFeatureChoiceGroups_gameFeatureChoiceGroupsExclusive)

def _InGameFeatureChoiceGroups_gameFeatureChoiceGroupsMultiple():
    return InGameFeatureChoiceGroups()

lazy_static(InGameFeatureChoiceGroups, "gameFeatureChoiceGroupsMultiple", _InGameFeatureChoiceGroups_gameFeatureChoiceGroupsMultiple)

