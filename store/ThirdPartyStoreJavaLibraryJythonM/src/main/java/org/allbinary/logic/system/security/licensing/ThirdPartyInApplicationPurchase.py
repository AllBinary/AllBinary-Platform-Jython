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

from ab.org.allbinary.logic.system.security.licensing.ThirdPartyInApplicationPurchaseInterface import ThirdPartyInApplicationPurchaseInterface


class ThirdPartyInApplicationPurchase(ThirdPartyInApplicationPurchaseInterface):
    

    def isPurchased(self, lockableFeature):
        return False
    

    def onCreate(self, anyType, stateObject):
        pass
    

    def onDestroy(self):
        pass
    

    def onStart(self):
        pass
    

    def onActivityResult(self, requestCode, resultCode, dataObject):
        pass
    

    def onSaveInstanceState(self, anyType):
        pass
    

    def onStop(self):
        pass
    

    def requestPurchase(self, lockableFeature):
        pass
    

    def requestReceipts(self):
        pass
    

    def add(self, lockableFeature):
        pass
    

    def getUserName(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def isEnabled(self):
        return False
    

    def requestProducts(self):
        pass
# from org.allbinary.logic.string.StringUtil import StringUtil


