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
# package org.allbinary.logic.java.characters

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class CharacterSetData(object):
    instance = None

    def _init_fields(self):
        self.US_ASCII = "US-ASCII"
        self.ISO_8859_1 = "ISO-8859-1"
        self.UTF_8 = "UTF-8"
        self.UTF_16 = "UTF-16"
        self.UTF_16BE = "UTF-16BE"
        self.UTF_16LE = "UTF-16LE"
    

    @staticmethod
    def getInstance():
        return CharacterSetData.instance
    

    def __init__(self):
        CharacterSetData._init_fields(self)


def _CharacterSetData_instance():
    return CharacterSetData()

lazy_static(CharacterSetData, "instance", _CharacterSetData_instance)

