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
# package org.allbinary.game.layer.hud.basic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.layer.hud.basic.HealthGraphic import HealthGraphic


@java_inherited_overloads
class ImageHealthGraphic(HealthGraphic):
    def _java_defaults(self):
        vars(self).setdefault("image", None)

    def _init_fields(self):
        if "image" not in vars(self): self.image = None
    

    def __init__(self, animationInterface, healthInterface, location, direction):
        ImageHealthGraphic._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationInterface import AnimationInterface
        from ab.org.allbinary.game.health.HealthInterface import HealthInterface
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        super(ImageHealthGraphic, self).__init__(animationInterface, healthInterface, location, direction)
        ImageHealthGraphic._init_fields(self)
        self.image = [None] * (self.healthInterface.getMaxHealth())
        imageCacheFactory = ImageCacheFactory.getInstance()
        for numOfHealth in range(0, self.max + 1):
            self.image[numOfHealth] = imageCacheFactory.get(self, numOfHealth + 1 * 10, 10)
        for numOfHealth in range(0, self.max + 1):
            for index in range(0, numOfHealth):
                self.animationInterface.paint(self.image[numOfHealth].getGraphics(), numOfHealth * 10, 0)
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.Anchor import Anchor
        graphics.drawImage(self.image[self.max], self.x, self.y, Anchor.TOP_LEFT)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationInterface import AnimationInterface
# from org.allbinary.game.health.HealthInterface import HealthInterface
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.image.ImageCacheFactory import ImageCacheFactory


