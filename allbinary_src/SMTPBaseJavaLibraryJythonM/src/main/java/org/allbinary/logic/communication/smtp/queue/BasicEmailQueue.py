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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.util.queue.BasicQueue import BasicQueue
from ab.org.allbinary.logic.communication.smtp.queue.EmailQueueInterface import EmailQueueInterface


@java_inherited_overloads
class BasicEmailQueue(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicQueue, EmailQueueInterface))
    instance = None
    basicEmailQueue = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        BasicEmailQueue._java_defaults(self)
        super(BasicEmailQueue, self).__init__()
        BasicEmailQueue._init_fields(self)
    

    @staticmethod
    def getInstance():
        with BasicEmailQueue._lock:
            return BasicEmailQueue._getInstance_unlocked()

    @staticmethod
    def _getInstance_unlocked():
        if BasicEmailQueue.basicEmailQueue is None:
            BasicEmailQueue.basicEmailQueue = BasicEmailQueue()
        return BasicEmailQueue.basicEmailQueue
    

    # throws Exception
    @java_hints(emailInterface="EmailInterface")
    def offer(self, emailInterface):
        with self._lock:
            return BasicEmailQueue.__dict__["_offer_unlocked"].__get__(self, BasicEmailQueue)(emailInterface)

    @java_hints(emailInterface="EmailInterface")
    def _offer_unlocked(self, emailInterface):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        getattr(self, "offer_jsig_object", self.offer)(emailInterface)
        self.post(emailInterface)
        return True
    

    @java_hints(emailInterface="EmailInterface")
    def remove_j1(self, emailInterface):
        with self._lock:
            return BasicEmailQueue.__dict__["_remove_j1_unlocked"].__get__(self, BasicEmailQueue)(emailInterface)

    @java_hints(emailInterface="EmailInterface")
    def _remove_j1_unlocked(self, emailInterface):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        self.remove(emailInterface)
    

    def remove_j0(self):
        with self._lock:
            return BasicEmailQueue.__dict__["_remove_j0_unlocked"].__get__(self, BasicEmailQueue)()

    def _remove_j0_unlocked(self):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        return None

    def remove(self, *args):
        implementation = BasicEmailQueue.__dict__.get("remove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, BasicEmailQueue)(*args)
        return super(BasicEmailQueue, self).remove(*args)
    

    # throws Exception
    @java_hints(emailInterface="EmailInterface")
    def post(self, emailInterface):
        with self._lock:
            return BasicEmailQueue.__dict__["_post_unlocked"].__get__(self, BasicEmailQueue)(emailInterface)

    @java_hints(emailInterface="EmailInterface")
    def _post_unlocked(self, emailInterface):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        if self.send(emailInterface):
            (getattr(self, "remove_j1", self.remove) if type(self).__name__ == "BasicEmailQueue" else self.remove)(emailInterface)
            self.processAllUnsent()
    

    # throws Exception
    def processAllUnsent(self):
        with self._lock:
            return BasicEmailQueue.__dict__["_processAllUnsent_unlocked"].__get__(self, BasicEmailQueue)()

    def _processAllUnsent_unlocked(self):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        size = self.queueVector.size()
        for index in range(0, size):
            emailInterface = self.queueVector.get(index)
            if self.send(emailInterface):
                (getattr(self, "remove_j1", self.remove) if type(self).__name__ == "BasicEmailQueue" else self.remove)(emailInterface)
                self.processAllUnsent()
    

    @java_hints(emailInterface="EmailInterface")
    def send(self, emailInterface):
        with self._lock:
            return BasicEmailQueue.__dict__["_send_unlocked"].__get__(self, BasicEmailQueue)(emailInterface)

    @java_hints(emailInterface="EmailInterface")
    def _send_unlocked(self, emailInterface):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.putF("Sending: " + (_js if [_js for _js in (emailInterface.log(),)][0] is not None else "null"), self, "send")
            Transport.send(emailInterface.getMimeMessage())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.putF("Email Send Debug: " + (_js if [_js for _js in (emailInterface.getDebugInfo(),)][0] is not None else "null"), self, "send")
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.put("Failed Email Send Debug: " + (_js if [_js for _js in (emailInterface.getDebugInfo(),)][0] is not None else "null"), self, "send", e)
            return False
# from javax.mail.Transport import Transport
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _BasicEmailQueue_instance():
    return BasicEmailQueue()

lazy_static(BasicEmailQueue, "instance", _BasicEmailQueue_instance)

