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


# Java interface
class ThirdPartyInApplicationPurchaseInterface(object):
    

    @java_hints(lockableFeature="LockableFeature")
    def isPurchased(self, lockableFeature):
        raise NotImplementedError()
    

    @java_hints(anyType="object", stateObject="object")
    def onCreate(self, anyType, stateObject):
        raise NotImplementedError()
    

    def onDestroy(self):
        raise NotImplementedError()
    

    def onStart(self):
        raise NotImplementedError()
    

    @java_hints(requestCode="int", resultCode="int", dataObject="object")
    def onActivityResult(self, requestCode, resultCode, dataObject):
        raise NotImplementedError()
    

    @java_hints(anyType="object")
    def onSaveInstanceState(self, anyType):
        raise NotImplementedError()
    

    def onStop(self):
        raise NotImplementedError()
    

    @java_hints(lockableFeature="LockableFeature")
    def requestPurchase(self, lockableFeature):
        raise NotImplementedError()
    

    def requestReceipts(self):
        raise NotImplementedError()
    

    @java_hints(lockableFeature="LockableFeature")
    def add(self, lockableFeature):
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def isEnabled(self):
        raise NotImplementedError()


