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
# package org.allbinary.thirdparty.store

from __future__ import absolute_import, division, print_function, unicode_literals



class ThirdPartyStore(object):

    def _init_fields(self):
        if "authorized" not in vars(self): self.authorized = False
        if "name" not in vars(self): self.name = None
    

    def __init__(self, name):
        ThirdPartyStore._init_fields(self)
        self.name = name
    

    def authorize(self, clientInformationInterface):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        pass
    

    def isAuthorized(self):
        return self.authorized
    

    def setAuthorized(self, authorized):
        self.authorized = authorized
    

    def getName(self):
        return self.name
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


