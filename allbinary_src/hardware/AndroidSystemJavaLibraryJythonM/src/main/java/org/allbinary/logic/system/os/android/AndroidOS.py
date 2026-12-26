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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem


@java_inherited_overloads
class AndroidOS(GenericOperatingSystem):
    def _java_defaults(self):
        vars(self).setdefault("stringBuffer", None)
        vars(self).setdefault("DEVICE_ID", None)
        vars(self).setdefault("DEVICE_SOFTWARE_VERSION", None)
        vars(self).setdefault("LINE_1_NUMBER", None)
        vars(self).setdefault("OUYA", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.stringBuffer = StringMaker()
        self.DEVICE_ID = "DeviceId"
        self.DEVICE_SOFTWARE_VERSION = "DeviceSoftwareVersion"
        self.LINE_1_NUMBER = "Line1Number"
        self.OUYA = "ouya"
    

    def __init__(self):
        AndroidOS._java_defaults(self)
        from ab.org.allbinary.logic.system.os.android.AndroidSystemProperties import AndroidSystemProperties
        from ab.org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        super(AndroidOS, self).__init__()
        AndroidOS._init_fields(self)
        SDK_VERSION = AndroidInfoFactory.getInstance().getVersion()
        if SDK_VERSION > 10:
            self.scalable = True
        properties = AndroidSystemProperties.getInstance()
        commonStrings = CommonSeps.getInstance()
        self.stringBuffer.append(self.DEVICE_ID)
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getDeviceId())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append(self.DEVICE_SOFTWARE_VERSION)
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getDeviceSoftwareVersion())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append(self.LINE_1_NUMBER)
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getLine1Number())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("NetworkCountryIso")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getNetworkCountryIso())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("NetworkOperator")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getNetworkOperator())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("NetworkOperatorName")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getNetworkOperatorName())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("NetworkType")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.appendint(int(properties.getNetworkType()))
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("PhoneType")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.appendint(int(properties.getPhoneType()))
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("SimCountryIso")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getSimCountryIso())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("SimOperator")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getSimOperator())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("SimOperatorName")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getSimOperatorName())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("SimSerialNumber")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getSimSerialNumber())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("SubscriberId")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getSubscriberId())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("VoiceMailAlphaTag")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getVoiceMailAlphaTag())
        self.stringBuffer.append(commonStrings.SPACE)
        self.stringBuffer.append("VoiceMailNumber")
        self.stringBuffer.append(commonStrings.EQUALS)
        self.stringBuffer.append(properties.getVoiceMailNumber())
        self.stringBuffer.append(commonStrings.SPACE)
    

    def isOverScan(self):
        from ab.org.allbinary.logic.system.os.android.AndroidSystemProperties import AndroidSystemProperties
        properties = AndroidSystemProperties.getInstance()
        if properties.getDevice().lower().find(self.OUYA) >= 0:
            return True
        return False
    

    def getOverScanXPercent(self):
        return 90
    

    def getOverScanYPercent(self):
        return 90
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        osBuffer = StringMaker()
        osBuffer.append(java_super_call(super(AndroidOS, self), "toString"))
        osBuffer.append(CommonSeps.getInstance().SPACE)
        osBuffer.append("Other System Info: \n")
        osBuffer.append(unicode(self.stringBuffer))
        return unicode(osBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


