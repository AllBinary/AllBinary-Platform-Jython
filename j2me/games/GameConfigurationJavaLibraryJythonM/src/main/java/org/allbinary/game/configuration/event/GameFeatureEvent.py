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
# package org.allbinary.game.configuration.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class GameFeatureEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("whatChanged", None)

    def _init_fields(self):
        if "whatChanged" not in vars(self): self.whatChanged = None
    

    def __init__(self, anyType, whatChanged):
        GameFeatureEvent._java_defaults(self)
        super(GameFeatureEvent, self).__init__(anyType)
        GameFeatureEvent._init_fields(self)
        self.whatChanged = whatChanged
    

    def getWhatChanged(self):
        return self.whatChanged
    

    def getGameOption(self):
        return self.getSource()


