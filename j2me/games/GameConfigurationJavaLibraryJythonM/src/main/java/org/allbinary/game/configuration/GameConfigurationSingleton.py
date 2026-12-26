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
# package org.allbinary.game.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameConfigurationSingleton(object):
    SINGLETON = None

    def _init_fields(self):
        if "list_" not in vars(self): self.list_ = None
        if "hashtable" not in vars(self): self.hashtable = None
    

    @staticmethod
    def getInstance():
        return GameConfigurationSingleton.SINGLETON
    

    def __init__(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        GameConfigurationSingleton._init_fields(self)
        self.list_ = BasicArrayListD()
        self.hashtable = StdUtil.getInstance().createHashtable()
    

    @java_hints(name="str")
    def getInstanceByName(self, name):
        return self.hashtable.get(name)
    

    def getOptionsBasicArrayList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
    

    @java_hints(gameConfiguration="GameConfiguration")
    def add(self, gameConfiguration):
        self.list_.add(gameConfiguration)
    

    def getHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.hashtable
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _GameConfigurationSingleton_SINGLETON():
    return GameConfigurationSingleton()

lazy_static(GameConfigurationSingleton, "SINGLETON", _GameConfigurationSingleton_SINGLETON)

