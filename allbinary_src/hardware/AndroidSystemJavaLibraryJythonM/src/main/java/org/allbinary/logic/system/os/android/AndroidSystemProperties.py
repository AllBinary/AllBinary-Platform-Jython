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
# package org.allbinary.logic.system.os.android

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AndroidSystemProperties(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
    

    @staticmethod
    def getInstance():
        return AndroidSystemProperties.SINGLETON
    

    @java_hints(context="Context")
    def __init__(self, context):
        from ab.android.content.Context import Context
        AndroidSystemProperties._init_fields(self)
    

    def getDeviceId(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def getDeviceSoftwareVersion(self):
        return self.commonStrings.DISABLE
    

    def getLine1Number(self):
        return self.commonStrings.DISABLE
    

    def getNetworkCountryIso(self):
        return self.commonStrings.DISABLE
    

    def getNetworkOperator(self):
        return self.commonStrings.DISABLE
    

    def getNetworkOperatorName(self):
        return self.commonStrings.DISABLE
    

    def getSimCountryIso(self):
        return self.commonStrings.DISABLE
    

    def getSimOperator(self):
        return self.commonStrings.DISABLE
    

    def getSimOperatorName(self):
        return self.commonStrings.DISABLE
    

    def getSimSerialNumber(self):
        return self.commonStrings.DISABLE
    

    def getSubscriberId(self):
        return self.commonStrings.DISABLE
    

    def getVoiceMailAlphaTag(self):
        return self.commonStrings.DISABLE
    

    def getVoiceMailNumber(self):
        return self.commonStrings.DISABLE
    

    def getNetworkType(self):
        return -1
    

    def getPhoneType(self):
        return -1
    

    def getBoard(self):
        from ab.android.os.Build import Build
        return Build.BOARD
    

    def getBrand(self):
        from ab.android.os.Build import Build
        return Build.BRAND
    

    def getDevice(self):
        from ab.android.os.Build import Build
        return Build.DEVICE
    

    def getFingerprint(self):
        from ab.android.os.Build import Build
        return Build.FINGERPRINT
    

    def getHost(self):
        from ab.android.os.Build import Build
        return Build.HOST
    

    def getId(self):
        from ab.android.os.Build import Build
        return Build.ID
    

    def getModel(self):
        from ab.android.os.Build import Build
        return Build.MODEL
    

    def getProduct(self):
        from ab.android.os.Build import Build
        return Build.PRODUCT
    

    def getTags(self):
        from ab.android.os.Build import Build
        return Build.TAGS
    

    def getTime(self):
        from ab.android.os.Build import Build
        return Build.TIME
    

    def getType(self):
        from ab.android.os.Build import Build
        return Build.TYPE
    

    def getUser(self):
        from ab.android.os.Build import Build
        return Build.USER
# from android.content.Context import Context
# from android.os.Build import Build
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _AndroidSystemProperties_SINGLETON():
    from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
    return AndroidSystemProperties(ResourceUtil.getInstance().getContext())

lazy_static(AndroidSystemProperties, "SINGLETON", _AndroidSystemProperties_SINGLETON)

