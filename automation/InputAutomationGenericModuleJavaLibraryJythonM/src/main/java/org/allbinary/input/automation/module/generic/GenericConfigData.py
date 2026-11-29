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
# package org.allbinary.input.automation.module.generic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GenericConfigData(object):
    RELATIVE_PATH = "./"
    CONFIG_PATH = "modules/configs/"
    MODULE_RELATIVE_PATH = None
    GAME_MODULE_RELATIVE_PATH = None
    MMO_GAME_MODULE_RELATIVE_PATH = None
    FREE_MMO_GAME_MODULE_RELATIVE_PATH = "free/"
    

    def __init__(self):
        pass


def _GenericConfigData_MODULE_RELATIVE_PATH():
    return unicode(GenericConfigData.RELATIVE_PATH + GenericConfigData.CONFIG_PATH) + "allbinary/input/automation/module/"

lazy_static(GenericConfigData, "MODULE_RELATIVE_PATH", _GenericConfigData_MODULE_RELATIVE_PATH)

def _GenericConfigData_GAME_MODULE_RELATIVE_PATH():
    return unicode(GenericConfigData.MODULE_RELATIVE_PATH) + "game/"

lazy_static(GenericConfigData, "GAME_MODULE_RELATIVE_PATH", _GenericConfigData_GAME_MODULE_RELATIVE_PATH)

def _GenericConfigData_MMO_GAME_MODULE_RELATIVE_PATH():
    return unicode(GenericConfigData.GAME_MODULE_RELATIVE_PATH) + "mmog/"

lazy_static(GenericConfigData, "MMO_GAME_MODULE_RELATIVE_PATH", _GenericConfigData_MMO_GAME_MODULE_RELATIVE_PATH)

