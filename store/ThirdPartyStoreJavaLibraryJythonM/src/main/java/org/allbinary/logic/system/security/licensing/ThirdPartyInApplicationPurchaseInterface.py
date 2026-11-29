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



# Java interface
class ThirdPartyInApplicationPurchaseInterface(object):
    

    def isPurchased(self, lockableFeature):
        raise NotImplementedError()
    

    def onCreate(self, anyType, stateObject):
        raise NotImplementedError()
    

    def onDestroy(self):
        raise NotImplementedError()
    

    def onStart(self):
        raise NotImplementedError()
    

    def onActivityResult(self, requestCode, resultCode, dataObject):
        raise NotImplementedError()
    

    def onSaveInstanceState(self, anyType):
        raise NotImplementedError()
    

    def onStop(self):
        raise NotImplementedError()
    

    def requestPurchase(self, lockableFeature):
        raise NotImplementedError()
    

    def requestReceipts(self):
        raise NotImplementedError()
    

    def add(self, lockableFeature):
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def isEnabled(self):
        raise NotImplementedError()


