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
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InApplicationPurchaseFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return InApplicationPurchaseFactory.instance
    

    def __init__(self):
        pass
    

    @java_hints(anyType="object", stateObject="object")
    def init(self, anyType, stateObject):
        pass
    

    @java_hints(anyType="object", stateObject="object")
    def onCreate(self, anyType, stateObject):
        pass
    

    def onStart(self):
        pass
    

    @java_hints(requestCode="int", resultCode="int", data="object")
    def onResult(self, requestCode, resultCode, data):
        pass
    

    @java_hints(anyType="object")
    def onSaveState(self, anyType):
        pass
    

    def onStop(self):
        pass
    

    def onDestroy(self):
        pass
    

    @java_hints(lockableFeature="LockableFeature")
    def purchase(self, lockableFeature):
        pass
    

    @java_hints(lockableFeature="LockableFeature")
    def isPurchased(self, lockableFeature):
        return False
    

    @java_hints(lockableFeature="LockableFeature")
    def add(self, lockableFeature):
        pass
    

    def getUserName(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def isEnabled(self):
        return False
# from org.allbinary.logic.string.StringUtil import StringUtil


def _InApplicationPurchaseFactory_instance():
    return InApplicationPurchaseFactory()

lazy_static(InApplicationPurchaseFactory, "instance", _InApplicationPurchaseFactory_instance)

