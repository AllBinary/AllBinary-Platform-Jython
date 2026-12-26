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
# package org.allbinary.game.midlet

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.midlet.DemoGameMidlet import DemoGameMidlet


@java_inherited_overloads
class SpecialDemoGameMidlet(DemoGameMidlet):
    

    @java_hints(clientInformationFactory="ClientInformationFactory", licenseLoadingType="LicenseLoadingType", demoSetupFactory="LicensedDemoSetupFactory", licenseCheckRunnableFactory="LicenseCheckRunnableFactory")
    def __init__(self, clientInformationFactory, licenseLoadingType, demoSetupFactory, licenseCheckRunnableFactory):
        from ab.org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
        super(SpecialDemoGameMidlet, self).__init__(clientInformationFactory)
    

    def initView(self):
        pass
    

    def preInit(self):
        from ab.org.allbinary.logic.system.security.licensing.LicenseServerInitFileUtil import LicenseServerInitFileUtil
        LicenseServerInitFileUtil().init()
# from org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
# from org.allbinary.logic.system.security.licensing.LicenseServerInitFileUtil import LicenseServerInitFileUtil


