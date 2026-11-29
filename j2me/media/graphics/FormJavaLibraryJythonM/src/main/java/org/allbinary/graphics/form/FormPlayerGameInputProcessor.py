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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class FormPlayerGameInputProcessor(Processor):
    def _java_defaults(self):
        vars(self).setdefault("playerGameInputCompositeInterface", None)

    def _init_fields(self):
        if "playerGameInputCompositeInterface" not in vars(self): self.playerGameInputCompositeInterface = None
    

    def __init__(self, playerGameInputCompositeInterface):
        FormPlayerGameInputProcessor._java_defaults(self)
        from ab.org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface
        super(FormPlayerGameInputProcessor, self).__init__()
        FormPlayerGameInputProcessor._init_fields(self)
        self.playerGameInputCompositeInterface = playerGameInputCompositeInterface
    

    # throws Exception
    def process(self):
        self.playerGameInputCompositeInterface.getPlayerGameInput().update()
# from org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface


