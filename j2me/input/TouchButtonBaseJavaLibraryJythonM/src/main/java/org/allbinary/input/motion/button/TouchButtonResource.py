# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals



class TouchButtonResource(object):

    def _init_fields(self):
        if "RESOURCE" not in vars(self): self.RESOURCE = None
        if "HINT" not in vars(self): self.HINT = None
    

    def __init__(self, resource, hint):
        TouchButtonResource._init_fields(self)
        self.RESOURCE = resource
        self.HINT = hint


