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
# package org.allbinary.game.layer.geographic.map

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.geographic.map.MiniMapLayer import MiniMapLayer


@java_inherited_overloads
class ImageMiniMapLayer(MiniMapLayer):
    def _java_defaults(self):
        vars(self).setdefault("image", None)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.graphics.Anchor import Anchor
        self.image = NullImage.NULL_IMAGE
        self.anchor = Anchor.TOP_LEFT
    

    @java_hints(geographicMapInterface="BasicGeographicMap", viewPosition="ViewPositionBase")
    def __init__(self, geographicMapInterface, viewPosition):
        ImageMiniMapLayer._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(ImageMiniMapLayer, self).__init__(geographicMapInterface, viewPosition)
        ImageMiniMapLayer._init_fields(self)
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.image.PaintableToImageUtil import PaintableToImageUtil
        aWidth = self.allBinaryTiledLayer.getWidth()
        aHeight = self.allBinaryTiledLayer.getHeight()
        self.image = PaintableToImageUtil.getImage(self.allBinaryTiledLayer, aWidth, aHeight)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawImage(self.image, self.x, self.y, self.anchor)
        self.paintDots(graphics)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.image.PaintableToImageUtil import PaintableToImageUtil
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


