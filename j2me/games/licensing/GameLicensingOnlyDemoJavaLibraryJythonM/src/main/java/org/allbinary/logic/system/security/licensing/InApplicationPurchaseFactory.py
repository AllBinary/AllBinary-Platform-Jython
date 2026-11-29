# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class InApplicationPurchaseFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return InApplicationPurchaseFactory.instance
    

    def __init__(self):
        pass
    

    def init(self, anyType, stateObject):
        pass
    

    def onCreate(self, anyType, stateObject):
        pass
    

    def onStart(self):
        pass
    

    def onResult(self, requestCode, resultCode, data):
        pass
    

    def onSaveState(self, anyType):
        pass
    

    def onStop(self):
        pass
    

    def onDestroy(self):
        pass
    

    def purchase(self, lockableFeature):
        pass
    

    def isPurchased(self, lockableFeature):
        return False
    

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

