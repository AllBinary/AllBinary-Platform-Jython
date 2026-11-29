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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class RegistrationConfiguration(object):
    SINGLETON = None

    def _init_fields(self):
        self.registrationCode = "No Registration Code"
        self.NAME = "registrationid"
    

    def __init__(self):
        RegistrationConfiguration._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RegistrationConfiguration.SINGLETON
    

    # throws Exception
    def read(self):
        pass
    

    # throws Exception
    def write(self):
        pass
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append("Registration Code: ").append(self.getRegistrationCode()))

    def __str__(self):
        return self.toString()
    

    def setRegistrationCode(self, registrationCode):
        self.registrationCode = registrationCode
    

    def getRegistrationCode(self):
        return self.registrationCode
# from org.allbinary.logic.string.StringMaker import StringMaker


def _RegistrationConfiguration_SINGLETON():
    return RegistrationConfiguration()

lazy_static(RegistrationConfiguration, "SINGLETON", _RegistrationConfiguration_SINGLETON)

