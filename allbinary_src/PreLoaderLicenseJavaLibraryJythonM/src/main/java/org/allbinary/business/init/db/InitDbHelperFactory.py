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
# package org.allbinary.business.init.db

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class InitDbHelperFactory(object):
    CLASSNAME = "org.allbinary.business.installer.InitDbCrypted"
    

    def __init__(self):
        pass
    

    # throws LicensingException
    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", databaseConnectionInfoInterface="DatabaseConnectionInfoInterface")
    def getInstance_j2(abeClientInformation, databaseConnectionInfoInterface):
        from ab.org.allbinary.logic.system.loader.AbeFactory import AbeFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        params = [None] * (1)
        classes = [None] * (1)
        classes[0] = DatabaseConnectionInfoInterface
        params[0] = databaseConnectionInfoInterface
        anyType = AbeFactory.getInstance().getInstance(abeClientInformation, InitDbHelperFactory.CLASSNAME, classes, params)
        return anyType
    

    # throws LicensingException
    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def getInstance_j1(abeClientInformation):
        from ab.org.allbinary.logic.system.loader.AbeFactory import AbeFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        anyType = AbeFactory.getInstance().getInstance(abeClientInformation, InitDbHelperFactory.CLASSNAME, None, None)
        return anyType

    @staticmethod
    def getInstance(*args):
        return getattr(InitDbHelperFactory, "getInstance_j" + unicode(len(args)))(*args)
# from org.allbinary.logic.system.loader.AbeFactory import AbeFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


