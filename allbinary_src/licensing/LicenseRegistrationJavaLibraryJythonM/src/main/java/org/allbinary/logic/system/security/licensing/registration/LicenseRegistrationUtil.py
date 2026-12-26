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
# package org.allbinary.logic.system.security.licensing.registration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class LicenseRegistrationUtil(object):
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", registrationId="str")
    def process(abeClientInformation, registrationId):
        with LicenseRegistrationUtil._lock:
            return LicenseRegistrationUtil._process_unlocked(abeClientInformation, registrationId)

    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", registrationId="str")
    def _process_unlocked(abeClientInformation, registrationId):
        from ab.org.allbinary.logic.system.security.licensing.registration.RegistrationConfiguration import RegistrationConfiguration
        from ab.org.allbinary.logic.system.security.licensing.registration.RegistrationConfiguration import RegistrationConfiguration
        from ab.org.allbinary.logic.system.security.licensing.registration.XmlRpcRemoteLicenseRegistrationClient import XmlRpcRemoteLicenseRegistrationClient
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.canvas.SpecialMessageUtil import SpecialMessageUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        try:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.put((_js if [_js for _js in (CommonLabels.getInstance().START_LABEL,)][0] is not None else "null") + "License Registration", "LicenseRegistrationUtil", commonStrings.PROCESS)
            registrationConfiguration = RegistrationConfiguration.getInstance()
            registrationConfiguration.setRegistrationCode(registrationId)
            registrationConfiguration.write()
            hashtable = abeClientInformation.toHashtable()
            hashtable.put(RegistrationConfiguration.getInstance().NAME, registrationId)
            hashtable.put("message", SpecialMessageUtil.getInstance().get())
            XmlRpcRemoteLicenseRegistrationClient(abeClientInformation).get(hashtable)
        except Exception as e:
            PreLogUtil.putOE("License Registration Exception", "LicenseRegistrationUtil", "License Registration", e)
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.canvas.SpecialMessageUtil import SpecialMessageUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.util.ABHashtable import ABHashtable


