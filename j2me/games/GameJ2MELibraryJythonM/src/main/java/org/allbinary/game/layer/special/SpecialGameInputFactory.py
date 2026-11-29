# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.layer.special

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class SpecialGameInputFactory(object):
    NO_SPECIAL_GAME_INPUT = None


def _SpecialGameInputFactory_NO_SPECIAL_GAME_INPUT():
    from ab.org.allbinary.game.layer.special.SpecialGameInput import SpecialGameInput
    return SpecialGameInput()

lazy_static(SpecialGameInputFactory, "NO_SPECIAL_GAME_INPUT", _SpecialGameInputFactory_NO_SPECIAL_GAME_INPUT)

