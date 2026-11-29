# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class LayerCaptionResources(object):
    instance = None

    def _init_fields(self):
        self.RESOURCE = "/unit_message_bubbled_box.png"
    

    @staticmethod
    def getInstance():
        return LayerCaptionResources.instance
    

    def __init__(self):
        LayerCaptionResources._init_fields(self)


def _LayerCaptionResources_instance():
    return LayerCaptionResources()

lazy_static(LayerCaptionResources, "instance", _LayerCaptionResources_instance)

