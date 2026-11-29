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
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.thread.PriorityRunnable import PriorityRunnable


class NullPriorityRunnable(PriorityRunnable):
    

    def getPriority(self):
        return 0
    

    def isDone(self):
        return True
    

    def reset(self):
        pass
    

    def run(self):
        pass


