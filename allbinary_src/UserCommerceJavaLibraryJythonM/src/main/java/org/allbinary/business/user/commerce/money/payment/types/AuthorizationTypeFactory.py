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
# package org.allbinary.business.user.commerce.money.payment.types

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AuthorizationTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.NONE = AuthorizationType("None")
        self.VOICE = AuthorizationType("Voice")
        self.RETINAL = AuthorizationType("Retinal")
        self.IMAGE = AuthorizationType("Image")
        self.DNA = AuthorizationType("DNA")
        self.PRINT = AuthorizationType("Print")
        self.CHIP = AuthorizationType("Chip")

    def __init__(self):
        AuthorizationTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AuthorizationTypeFactory.instance
from ab.org.allbinary.business.user.commerce.money.payment.types.AuthorizationType import AuthorizationType


def _AuthorizationTypeFactory_instance():
    return AuthorizationTypeFactory()

lazy_static(AuthorizationTypeFactory, "instance", _AuthorizationTypeFactory_instance)

