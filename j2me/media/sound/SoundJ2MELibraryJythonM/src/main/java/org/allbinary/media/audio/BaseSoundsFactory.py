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
# package org.allbinary.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.media.audio.SoundsFactoryInterface import SoundsFactoryInterface


class BaseSoundsFactory(SoundsFactoryInterface):

    def _init_fields(self):
        if "initialized" not in vars(self): self.initialized = False

    def __init__(self):
        BaseSoundsFactory._init_fields(self)
    

    def init(self):
        pass
    

    # throws Exception
    def getSoundInterfaceArray(self):
        return [None] * (0)
    

    def setInitialized(self, initialized):
        self.initialized = initialized
    

    def isInitialized(self):
        return self.initialized


