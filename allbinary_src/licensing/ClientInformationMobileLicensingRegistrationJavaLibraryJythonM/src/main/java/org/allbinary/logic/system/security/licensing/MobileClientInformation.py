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

from ab.java.lang.JavaBoxes import Integer
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.system.security.licensing.AbeClientInformation import AbeClientInformation


@java_inherited_overloads
class MobileClientInformation(AbeClientInformation):
    DESC = "Mobile"
    ANDROID_DESC = None
    

    @java_hints(name="str", version="str", specialName="str", shortName="str")
    def __init__(self, name, version, specialName, shortName):
        from ab.org.allbinary.logic.system.security.licensing.PartnerIdentifierFileUtil import PartnerIdentifierFileUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        super(MobileClientInformation, self).__init__(name, version, unicode(StringMaker().append(specialName).append(CommonSeps.getInstance().SPACE).append(PartnerIdentifierFileUtil.getInstance().get())), shortName)
        string = self.getSpecialName()
        number = java_substring(string, (_jw if [_jw for _jw in (len(string) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        if Integer.getInteger(number) is None:
            self.setHardSale(False)
        commonStrings = CommonStrings.getInstance()
        if java_predicate(self, "isHardSale"):
            self.logUtil.putF("Use Hard Coded Selling", self, commonStrings.CONSTRUCTOR)
        else:
            self.logUtil.putF("Don't Use Hard Coded Selling", self, commonStrings.CONSTRUCTOR)
    

    def toHashtable(self):
        from ab.org.allbinary.logic.system.security.licensing.registration.RegistrationConfiguration import RegistrationConfiguration
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = java_super_call(super(MobileClientInformation, self), "toHashtable")
        registrationConfiguration = RegistrationConfiguration.getInstance()
        hashtable.put(registrationConfiguration.NAME, registrationConfiguration.getRegistrationCode())
        return hashtable
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.registration.RegistrationConfiguration import RegistrationConfiguration
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable


def _MobileClientInformation_ANDROID_DESC():
    return "Android" + (MobileClientInformation.DESC if MobileClientInformation.DESC is not None else "null")

lazy_static(MobileClientInformation, "ANDROID_DESC", _MobileClientInformation_ANDROID_DESC)

