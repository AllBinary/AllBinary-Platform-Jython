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
# package org.allbinary.logic.communication.smtp.queue

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class EmailQueueFactory(object):
    emailQueueInterface = None
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance():
        return EmailQueueFactory.emailQueueInterface


def _EmailQueueFactory_emailQueueInterface():
    from ab.org.allbinary.logic.communication.smtp.queue.BasicEmailQueue import BasicEmailQueue
    return BasicEmailQueue.getInstance()

lazy_static(EmailQueueFactory, "emailQueueInterface", _EmailQueueFactory_emailQueueInterface)

