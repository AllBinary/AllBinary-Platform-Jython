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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class LicenseLoadingTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.INITIAL_LOADING = LicenseLoadingType("Initial Loading")
        self.GAME_START = LicenseLoadingType("Game Start")
        self.LOGIN = LicenseLoadingType("Login")
        self.OTHER = LicenseLoadingType("Other/Usually The First Non Demo Level")

    def __init__(self):
        LicenseLoadingTypeFactory._init_fields(self)
    

    @staticmethod
    def getIntance():
        return LicenseLoadingTypeFactory.instance
from ab.org.allbinary.game.midlet.LicenseLoadingType import LicenseLoadingType


def _LicenseLoadingTypeFactory_instance():
    return LicenseLoadingTypeFactory()

lazy_static(LicenseLoadingTypeFactory, "instance", _LicenseLoadingTypeFactory_instance)

